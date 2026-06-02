# -*- coding: utf-8 -*-
"""
cf-killer: Cloudflare 5s 盾自动求解 + 页面批量抓取工具

基于 CloakBrowser（Chromium C++ 源码级反检测浏览器）。

Usage:
    from cf_killer import fetch_all, fetch_url, CFPageFetcher

    # 批量抓取
    results = fetch_all(["https://example.com", ...], headless=True)

    # 单页抓取
    result = fetch_url("https://example.com")

    # 异步上下文管理器
    async with CFPageFetcher(headless=True) as fetcher:
        results = await fetcher.fetch_batch(urls)
        await fetcher.download_file(pdf_url, "output.pdf")
"""

from .core import (
    CFSolver,
    CFPageFetcher,
    fetch_all,
    fetch_urls,
    fetch_url,
)

__all__ = [
    "CFSolver",
    "CFPageFetcher",
    "fetch_all",
    "fetch_urls",
    "fetch_url",
]

__version__ = "0.1.0"
