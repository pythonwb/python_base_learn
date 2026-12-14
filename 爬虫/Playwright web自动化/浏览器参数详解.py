def launch(
        self,
        *,
        executable_path: typing.Optional[typing.Union[str, pathlib.Path]] = None,
        channel: typing.Optional[str] = None,
        args: typing.Optional[typing.Sequence[str]] = None,
        ignore_default_args: typing.Optional[
            typing.Union[bool, typing.Sequence[str]]
        ] = None,
        handle_sigint: typing.Optional[bool] = None,
        handle_sigterm: typing.Optional[bool] = None,
        handle_sighup: typing.Optional[bool] = None,
        timeout: typing.Optional[float] = None,
        env: typing.Optional[typing.Dict[str, typing.Union[str, float, bool]]] = None,
        headless: typing.Optional[bool] = None,
        devtools: typing.Optional[bool] = None,
        proxy: typing.Optional[ProxySettings] = None,
        downloads_path: typing.Optional[typing.Union[str, pathlib.Path]] = None,
        slow_mo: typing.Optional[float] = None,
        traces_dir: typing.Optional[typing.Union[str, pathlib.Path]] = None,
        chromium_sandbox: typing.Optional[bool] = None,
        firefox_user_prefs: typing.Optional[
            typing.Dict[str, typing.Union[str, float, bool]]
        ] = None
) -> "Browser":
    """BrowserType.launch

    Returns the browser instance.

    **Usage**

    You can use `ignoreDefaultArgs` to filter out `--mute-audio` from default arguments:

    ```py
    browser = playwright.chromium.launch( # or \"firefox\" or \"webkit\".
        ignore_default_args=[\"--mute-audio\"]
    )
    ```

    > **Chromium-only** Playwright can also be used to control the Google Chrome or Microsoft Edge browsers, but it
    works best with the version of Chromium it is bundled with. There is no guarantee it will work with any other
    version. Use `executablePath` option with extreme caution.
    >
    > If Google Chrome (rather than Chromium) is preferred, a
    [Chrome Canary](https://www.google.com/chrome/browser/canary.html) or
    [Dev Channel](https://www.chromium.org/getting-involved/dev-channel) build is suggested.
    >
    > Stock browsers like Google Chrome and Microsoft Edge are suitable for tests that require proprietary media codecs
    for video playback. See
    [this article](https://www.howtogeek.com/202825/what%E2%80%99s-the-difference-between-chromium-and-chrome/) for
    other differences between Chromium and Chrome.
    [This article](https://chromium.googlesource.com/chromium/src/+/lkgr/docs/chromium_browser_vs_google_chrome.md)
    describes some differences for Linux users.

    Parameters
    ----------
    note executable_path : Union[pathlib.Path, str, None] 可以自定义浏览器的启动路径
        Path to a browser executable to run instead of the bundled one. If `executablePath` is a relative path, then it is
        resolved relative to the current working directory. Note that Playwright only works with the bundled Chromium,
        Firefox or WebKit, use at your own risk.
    channel : Union[str, None]
        Browser distribution channel.  Supported values are "chrome", "chrome-beta", "chrome-dev", "chrome-canary",
        "msedge", "msedge-beta", "msedge-dev", "msedge-canary". Read more about using
        [Google Chrome and Microsoft Edge](../browsers.md#google-chrome--microsoft-edge).
    args : Union[Sequence[str], None]
        **NOTE** Use custom browser args at your own risk, as some of them may break Playwright functionality.

        Additional arguments to pass to the browser instance. The list of Chromium flags can be found
        [here](https://peter.sh/experiments/chromium-command-line-switches/).
    ignore_default_args : Union[Sequence[str], bool, None]
        If `true`, Playwright does not pass its own configurations args and only uses the ones from `args`. If an array is
        given, then filters out the given default arguments. Dangerous option; use with care. Defaults to `false`.
    handle_sigint : Union[bool, None]
        Close the browser process on Ctrl-C. Defaults to `true`.
    handle_sigterm : Union[bool, None]
        Close the browser process on SIGTERM. Defaults to `true`.
    handle_sighup : Union[bool, None]
        Close the browser process on SIGHUP. Defaults to `true`.
    note timeout : Union[float, None]  等待浏览器超时的时间
        Maximum time in milliseconds to wait for the browser instance to start. Defaults to `30000` (30 seconds). Pass `0`
        to disable timeout.
    env : Union[Dict[str, Union[bool, float, str]], None]
        Specify environment variables that will be visible to the browser. Defaults to `process.env`.
    headless : Union[bool, None]
        Whether to run browser in headless mode. More details for
        [Chromium](https://developers.google.com/web/updates/2017/04/headless-chrome) and
        [Firefox](https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Headless_mode). Defaults to `true` unless the
        `devtools` option is `true`.
    devtools : Union[bool, None]
        **Chromium-only** Whether to auto-open a Developer Tools panel for each tab. If this option is `true`, the
        `headless` option will be set `false`.
    note proxy : Union[{server: str, bypass: Union[str, None], username: Union[str, None], password: Union[str, None]}, None]
        Network proxy settings. 用于设置代理
    note downloads_path : Union[pathlib.Path, str, None]
        If specified, accepted downloads are downloaded into this directory. Otherwise, temporary directory is created and
        is deleted when browser is closed. In either case, the downloads are deleted when the browser context they were
        created in is closed. 用于设置文件的下载路径
    slow_mo : Union[float, None]
        Slows down Playwright operations by the specified amount of milliseconds. Useful so that you can see what is going
        on.
    traces_dir : Union[pathlib.Path, str, None]
        If specified, traces are saved into this directory.
    chromium_sandbox : Union[bool, None]
        Enable Chromium sandboxing. Defaults to `false`.
    firefox_user_prefs : Union[Dict[str, Union[bool, float, str]], None]
        Firefox user preferences. Learn more about the Firefox user preferences at
        [`about:config`](https://support.mozilla.org/en-US/kb/about-config-editor-firefox).

    Returns
    -------
    Browser
    """