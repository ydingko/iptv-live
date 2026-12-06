#!/usr/bin/env python3
import urllib.request
import urllib.parse

URLS = [
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/00_国内/00_中国/央视/央视.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/00_国内/00_中国/卫视/卫视.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/00_国内/00_中国/音乐/音乐.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/01_港澳台/香港/综合/综合.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/01_港澳台/香港/影视/影视.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/01_港澳台/香港/新闻/新闻.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/01_港澳台/台湾/综合/综合.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/01_港澳台/台湾/影视/影视.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/01_港澳台/台湾/少儿/少儿.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/01_港澳台/台湾/新闻/新闻.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/01_港澳台/澳门/综合/综合.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/02_亚洲/日本/综合/综合.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/02_亚洲/韩国/综合/综合.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/02_亚洲/新加坡/影视/影视.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/02_亚洲/新加坡/综合/综合.m3u",
    "https://raw.githubusercontent.com/allvinhsw/iptv-live/main/verified/05_美洲/美国/影视/影视.m3u",
]

def encode_url(url):
    p = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((p.scheme, p.netloc, urllib.parse.quote(p.path), p.query, p.fragment))

def main():
    output = ["#EXTM3U"]
    seen_urls = set()

    for raw_url in URLS:
        try:
            req = urllib.request.Request(encode_url(raw_url), headers={"User-Agent": "Mozilla/5.0"})
            text = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
            lines = text.splitlines()
            i = 0
            while i < len(lines):
                line = lines[i].strip()
                if line.startswith("#EXTINF"):
                    block = [line]
                    j = i + 1
                    while j < len(lines) and lines[j].strip().startswith("#"):
                        block.append(lines[j].strip())
                        j += 1
                    if j < len(lines):
                        stream_url = lines[j].strip()
                        if stream_url.startswith(("http", "rtmp")) and stream_url not in seen_urls:
                            seen_urls.add(stream_url)
                            output.extend(block)
                            output.append(stream_url)
                        i = j
                i += 1
        except Exception as e:
            print(f"抓取失败 {raw_url}: {e}")

    with open("my_verified.m3u", "w", encoding="utf-8") as f:
        f.write("\n".join(output) + "\n")
    print(f"合并完成，共去重保留 {len(seen_urls)} 条有效线路")

if __name__ == "__main__":
    main()
