import os
import subprocess

def build():
    if os.path.exists("telegram.bundle.js"):
        print("✅ telegram.bundle.js already exists.")
        return

    print("📦 Installing Node dependencies for GramJS browser bundle...")
    subprocess.run(["npm", "init", "-y"], check=True)
    subprocess.run([
        "npm", "install",
        "telegram@2.26.22", "buffer", "process", "events",
        "util", "stream-browserify", "crypto-browserify",
        "browserify-zlib", "assert", "path-browserify", "esbuild"
    ], check=True)

    entry_code = """
import { Buffer } from "buffer";
import process from "process";
window.Buffer = Buffer;
window.process = process;
window.global = window;
import { Api, TelegramClient } from "telegram";
import { StringSession } from "telegram/sessions";
window.GramJS = { Api, TelegramClient, StringSession };
"""
    with open("entry.js", "w", encoding="utf-8") as f:
        f.write(entry_code)

    build_script = """
const esbuild = require("esbuild");
esbuild.buildSync({
  entryPoints: ["entry.js"],
  bundle: true,
  minify: true,
  format: "iife",
  platform: "browser",
  outfile: "telegram.bundle.js",
  alias: {
    net: "path-browserify",
    fs: "path-browserify",
    os: "path-browserify",
    crypto: "crypto-browserify",
    stream: "stream-browserify",
    zlib: "browserify-zlib",
    assert: "assert",
    util: "util",
    events: "events",
    buffer: "buffer",
    process: "process/browser"
  }
});
console.log("🚀 Built telegram.bundle.js successfully!");
"""
    with open("bundle.js", "w", encoding="utf-8") as f:
        f.write(build_script)

    subprocess.run(["node", "bundle.js"], check=True)

if __name__ == "__main__":
    build()
