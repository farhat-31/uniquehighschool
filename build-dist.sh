#!/bin/sh
# Copies the public site into dist/ for Cloudflare Pages (leaves out server-only files).
cd "$(dirname "$0")" && rm -rf dist && mkdir dist
cp -r *.html css js images thumbs admin data dist/
rm -rf dist/images/uploads
printf '/admin/*\n  X-Robots-Tag: noindex, nofollow\n/data/*\n  Cache-Control: no-store\n' > dist/_headers
