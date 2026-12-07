#!/usr/bin/env python3
"""Create or update a model on Thingport via its /api/mcp Streamable HTTP endpoint.

Reads a part folder's `thingport.json` manifest:
  - If `model_id` is absent (or `--create` is passed): calls `upload_model` and saves the
    returned `model_id` back into `thingport.json` (unless `--no-save-id`).
  - If `model_id` is present in `thingport.json` (or `--model-id` is passed): runs in
    update mode using `edit_model`, `list_model_files`, `rename_model_file` /
    `remove_model_file`, `add_model_files`, and optionally `edit_model_images`.

Usage:
    # Create (first upload) or auto-update (when thingport.json has model_id):
    THINGPORT_TOKEN=tp_... python3 scripts/upload_to_thingport.py parts/radio-mount

    # Update only a specific file (e.g. after re-baking slicer settings into the 3MF):
    THINGPORT_TOKEN=tp_... python3 scripts/upload_to_thingport.py parts/radio-mount --files radio_mount.3mf

    # Update metadata only (title, README description, category, tags):
    THINGPORT_TOKEN=tp_... python3 scripts/upload_to_thingport.py parts/radio-mount --metadata-only

    # Also replace gallery images during update:
    THINGPORT_TOKEN=tp_... python3 scripts/upload_to_thingport.py parts/radio-mount --images

    # Preview without uploading:
    python3 scripts/upload_to_thingport.py parts/radio-mount --dry-run

Environment variables:
    THINGPORT_TOKEN   Required (unless --dry-run): Bearer API token from Thingport Profile -> API token
                      (ensure upload_model / edit_model / add_model_files / remove_model_file /
                      rename_model_file / edit_model_images permissions are Allowed as needed).
    THINGPORT_URL     Optional MCP endpoint URL
                      (default: https://thingport.maxpower47.duckdns.org/api/mcp).
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_URL = "https://thingport.maxpower47.duckdns.org/api/mcp"
MAX_TOTAL_BYTES = 24 * 1024 * 1024  # Thingport 24 MB cap per MCP call


def load_description(part_dir: Path, manifest: dict) -> str:
    if "description" in manifest:
        desc = manifest["description"]
    elif "description_file" in manifest:
        desc = (part_dir / manifest["description_file"]).read_text(encoding="utf-8")
    else:
        return ""
    # Strip relative markdown image links (e.g. ![...](preview.png)) since images go in the gallery
    desc = re.sub(r"(?m)^!\[[^\]]*\]\((?!https?://)[^)]+\)\s*\n?", "", desc)
    return desc.strip()


def encode_file(path: Path) -> tuple[str, int]:
    raw = path.read_bytes()
    return base64.b64encode(raw).decode("ascii"), len(raw)


def parse_mcp_response(content_type: str, body: bytes) -> dict:
    text = body.decode("utf-8", errors="replace").strip()
    if "text/event-stream" in content_type.lower() or text.startswith("event:") or text.startswith("data:"):
        last_msg = None
        for line in text.splitlines():
            if line.startswith("data:"):
                payload = line[5:].strip()
                if payload:
                    last_msg = json.loads(payload)
        if last_msg is None:
            raise RuntimeError(f"Empty SSE response from MCP server: {text[:300]}")
        return last_msg
    return json.loads(text)


class ThingportMCPClient:
    def __init__(self, url: str, token: str):
        self.url = url
        self.token = token
        self.session_id: str | None = None
        self._req_id = 0

    def _post(self, payload: dict, timeout: int = 120) -> dict | None:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "Authorization": f"Bearer {self.token}",
        }
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id

        req = urllib.request.Request(
            self.url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                self.session_id = resp.headers.get("Mcp-Session-Id") or self.session_id
                body = resp.read()
                if resp.status == 202 or not body.strip():
                    return None
                ct = resp.headers.get("Content-Type", "")
                return parse_mcp_response(ct, body)
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"HTTP {e.code} from {self.url}: {err_body}") from e

    def initialize(self) -> None:
        self._req_id += 1
        init_resp = self._post(
            {
                "jsonrpc": "2.0",
                "id": self._req_id,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2025-03-26",
                    "capabilities": {},
                    "clientInfo": {"name": "elt-antenna-uploader", "version": "1.1.0"},
                },
            }
        )
        if init_resp and "error" in init_resp:
            raise RuntimeError(f"MCP initialize failed: {init_resp['error']}")

        self._post({"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}})

    def call_tool(self, name: str, arguments: dict, timeout: int = 180) -> tuple[str, dict | None]:
        self._req_id += 1
        resp = self._post(
            {
                "jsonrpc": "2.0",
                "id": self._req_id,
                "method": "tools/call",
                "params": {"name": name, "arguments": arguments},
            },
            timeout=timeout,
        )
        if not resp:
            raise RuntimeError(f"No response returned from {name}")
        if "error" in resp:
            raise RuntimeError(f"MCP {name} error: {resp['error']}")

        result = resp.get("result", {})
        texts = [b["text"] for b in result.get("content", []) if b.get("type") == "text"]
        joined = "\n".join(texts).strip()
        if result.get("isError"):
            raise RuntimeError(f"{name} reported error: {joined or result}")

        parsed = None
        if joined:
            try:
                parsed = json.loads(joined)
            except json.JSONDecodeError:
                parsed = None
        return joined, parsed


def build_files_payload(part_dir: Path, filenames: list[str]) -> tuple[list[dict], int]:
    payload = []
    total = 0
    for fname in filenames:
        fpath = part_dir / fname
        if not fpath.is_file():
            raise FileNotFoundError(f"Missing file: {fpath}")
        b64, size = encode_file(fpath)
        total += size
        payload.append({"name": fpath.name, "base64": b64})
        print(f"  file  : {fpath.name} ({size / 1024:.1f} KB)")
    return payload, total


def build_images_payload(part_dir: Path, imagenames: list[str]) -> tuple[list[str], int]:
    payload = []
    total = 0
    for iname in imagenames:
        ipath = part_dir / iname
        if not ipath.is_file():
            raise FileNotFoundError(f"Missing image: {ipath}")
        b64, size = encode_file(ipath)
        total += size
        payload.append(b64)
        print(f"  image : {ipath.name} ({size / 1024:.1f} KB)")
    return payload, total


def update_existing_model(
    client: ThingportMCPClient,
    model_id: str,
    part_dir: Path,
    manifest: dict,
    files_payload: list[dict],
    images_payload: list[str],
    update_metadata: bool,
    update_images: bool,
) -> None:
    if update_metadata:
        print(f"Updating metadata via edit_model ({model_id}) ...")
        edit_args: dict = {
            "model_id": model_id,
            "title": manifest["title"],
            "description": load_description(part_dir, manifest),
        }
        if manifest.get("category_id"):
            edit_args["category_id"] = manifest["category_id"]
        if manifest.get("tags"):
            edit_args["tags"] = manifest["tags"]
        if manifest.get("license"):
            edit_args["license"] = manifest["license"]
        text, _ = client.call_tool("edit_model", edit_args)
        print(f"  edit_model OK: {text[:200]}")

    if files_payload:
        print(f"Checking existing files on {model_id} ...")
        _, existing_data = client.call_tool("list_model_files", {"model_id": model_id})
        existing_files = (existing_data or {}).get("files", [])

        incoming_names = {f["name"] for f in files_payload}
        matching_plates = [
            ef for ef in existing_files if ef.get("name") in incoming_names and ef.get("kind") == "plate"
        ]
        matching_supporting = [
            ef for ef in existing_files if ef.get("name") in incoming_names and ef.get("kind") != "plate"
        ]
        total_existing_plates = sum(1 for ef in existing_files if ef.get("kind") == "plate")

        # For plates being replaced, rename old copies out of the way first so:
        # 1) we never violate Thingport's "can't remove a model's only plate" rule, and
        # 2) add_model_files keeps the exact original filename without an auto-numbered suffix.
        plates_to_delete_after: list[dict] = []
        plates_removed_before = 0
        for ef in matching_plates:
            old_name = ef["name"]
            temp_name = f"_replacing_{old_name}"
            try:
                print(f"  renaming old plate {old_name} -> {temp_name} ...")
                client.call_tool(
                    "rename_model_file",
                    {"model_id": model_id, "file_id": ef["id"], "name": temp_name},
                )
                plates_to_delete_after.append(ef)
            except RuntimeError as exc:
                # Fallback if token lacks rename_model_file permission and >1 plate remains
                if total_existing_plates - plates_removed_before > 1:
                    print(f"  rename unavailable ({exc}); removing old plate {old_name} before re-upload ...")
                    client.call_tool("remove_model_file", {"model_id": model_id, "file_id": ef["id"]})
                    plates_removed_before += 1
                else:
                    raise

        for ef in matching_supporting:
            print(f"  removing old supporting file {ef['name']} ...")
            client.call_tool("remove_model_file", {"model_id": model_id, "file_id": ef["id"]})

        print(f"Uploading {len(files_payload)} file(s) via add_model_files ...")
        text, _ = client.call_tool(
            "add_model_files",
            {"model_id": model_id, "files": files_payload},
            timeout=180,
        )
        print(f"  add_model_files OK: {text[:240]}")

        for ef in plates_to_delete_after:
            print(f"  cleaning up replaced plate {ef['name']} ({ef['id']}) ...")
            client.call_tool("remove_model_file", {"model_id": model_id, "file_id": ef["id"]})

    if update_images and images_payload:
        print(f"Replacing gallery images on {model_id} ...")
        _, img_data = client.call_tool("list_model_images", {"model_id": model_id})
        old_ids = [img["id"] for img in (img_data or {}).get("images", []) if not img.get("generated")]
        img_args: dict = {
            "model_id": model_id,
            "add": images_payload,
            "added_first": True,
        }
        if old_ids:
            img_args["remove"] = old_ids
        text, _ = client.call_tool("edit_model_images", img_args, timeout=180)
        print(f"  edit_model_images OK: {text[:240]}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Create or update a Thingport model via /api/mcp")
    ap.add_argument("part_dir", type=Path, help="Part folder containing thingport.json (e.g. parts/radio-mount)")
    ap.add_argument("--url", default=os.environ.get("THINGPORT_URL", DEFAULT_URL), help="Thingport MCP URL")
    ap.add_argument("--model-id", help="Existing Thingport model_id to update (overrides thingport.json)")
    ap.add_argument("--create", action="store_true", help="Force creating a brand-new model even if model_id is set")
    ap.add_argument("--files", nargs="+", metavar="FILE", help="Update mode: replace only these file(s)")
    ap.add_argument("--metadata-only", action="store_true", help="Update mode: only update title/description/tags/category")
    ap.add_argument("--images", action="store_true", help="Update mode: also replace gallery images from manifest")
    ap.add_argument("--no-save-id", action="store_true", help="Create mode: do not write model_id back into thingport.json")
    ap.add_argument("--dry-run", action="store_true", help="Validate manifest and payload sizes without uploading")
    args = ap.parse_args()

    part_dir = args.part_dir.resolve()
    manifest_path = part_dir / "thingport.json"
    if not manifest_path.is_file():
        print(f"Error: {manifest_path} not found", file=sys.stderr)
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    model_id = None if args.create else (args.model_id or manifest.get("model_id"))
    is_update = bool(model_id)

    if not is_update and (args.files or args.metadata_only):
        print("Error: --files and --metadata-only require an existing model_id (in thingport.json or --model-id).", file=sys.stderr)
        return 1

    # Decide what to send
    if is_update:
        if args.metadata_only:
            file_list: list[str] = []
            update_metadata = True
        elif args.files:
            file_list = args.files
            update_metadata = False
        else:
            file_list = manifest.get("files", [])
            update_metadata = True
        image_list = manifest.get("images", []) if args.images else []
    else:
        file_list = manifest.get("files", [])
        image_list = manifest.get("images", [])
        update_metadata = True

    try:
        files_payload, files_bytes = build_files_payload(part_dir, file_list)
        images_payload, images_bytes = build_images_payload(part_dir, image_list)
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if not is_update and not files_payload:
        print("Error: manifest lists no files to upload", file=sys.stderr)
        return 1

    if is_update:
        if files_bytes > MAX_TOTAL_BYTES:
            print(f"Error: files payload {files_bytes / (1024*1024):.2f} MB exceeds 24 MB limit", file=sys.stderr)
            return 1
        if images_bytes > MAX_TOTAL_BYTES:
            print(f"Error: images payload {images_bytes / (1024*1024):.2f} MB exceeds 24 MB limit", file=sys.stderr)
            return 1
    else:
        total_bytes = files_bytes + images_bytes
        if total_bytes > MAX_TOTAL_BYTES:
            print(f"Error: total payload {total_bytes / (1024*1024):.2f} MB exceeds 24 MB limit", file=sys.stderr)
            return 1

    mode_label = f"UPDATE ({model_id})" if is_update else "CREATE (new model)"
    print(f"\nMode       : {mode_label}")
    print(f"Title      : {manifest['title']}")
    print(f"Category ID: {manifest.get('category_id', '(none)')}")
    print(f"Tags       : {', '.join(manifest.get('tags', []))}")
    if is_update:
        print(f"Metadata   : {'update' if update_metadata else 'skip'}")
        print(f"Files      : {len(files_payload)} ({files_bytes / (1024*1024):.2f} MB)")
        print(f"Images     : {len(images_payload)} ({images_bytes / (1024*1024):.2f} MB)")
    else:
        print(f"Total raw  : {(files_bytes + images_bytes) / (1024*1024):.2f} MB (limit 24.00 MB)")

    if args.dry_run:
        print("\nDry run OK — ready to run.")
        return 0

    token = os.environ.get("THINGPORT_TOKEN", "").strip()
    if not token:
        print("Error: set THINGPORT_TOKEN=tp_... in your environment to upload.", file=sys.stderr)
        return 1

    print(f"\nConnecting to {args.url} ...")
    client = ThingportMCPClient(args.url, token)
    client.initialize()

    if is_update:
        update_existing_model(
            client=client,
            model_id=model_id,
            part_dir=part_dir,
            manifest=manifest,
            files_payload=files_payload,
            images_payload=images_payload,
            update_metadata=update_metadata,
            update_images=args.images,
        )
        print(f"\nUpdate complete: https://thingport.maxpower47.duckdns.org/models/{model_id}")
        return 0

    tool_args: dict = {
        "title": manifest["title"],
        "description": load_description(part_dir, manifest),
        "files": files_payload,
    }
    if images_payload:
        tool_args["images"] = images_payload
    if manifest.get("category_id"):
        tool_args["category_id"] = manifest["category_id"]
    if manifest.get("collection_id"):
        tool_args["collection_id"] = manifest["collection_id"]
    if manifest.get("tags"):
        tool_args["tags"] = manifest["tags"]

    print("Uploading new model via MCP upload_model ...")
    text, parsed = client.call_tool("upload_model", tool_args, timeout=180)
    print("\nThingport response:")
    print(text)

    new_id = (parsed or {}).get("id")
    if new_id and not args.no_save_id:
        manifest["model_id"] = new_id
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"\nSaved model_id={new_id} to {manifest_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
