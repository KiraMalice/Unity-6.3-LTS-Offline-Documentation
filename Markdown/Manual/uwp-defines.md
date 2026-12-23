---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/uwp-defines.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/uwp-defines.html"
source_sha256: 524513f1c2e6e7c1da65faf2e042de316972d75642f683f9af2617e0cc1f212d
---

# UWP scripting symbols

Unity has a range of built-in scripting symbols which represent options that you can use in your scripts to selectively include or exclude portions of code from compilation. For more information on conditional compilation, refer to [Conditional compilation](platform-dependent-compilation.md).

**Note:** You can also refer to scripting symbols can as define symbols, preprocessor defines, or defines.

Unity automatically defines these scripting symbols for Universal Windows Platform (UWP):

| **Scripting symbol** | **Description** |
| --- | --- |
| `UNITY_WINRT` | Defined on all scripts. |
| `UNITY_WSA` | Defined on all scripts. |
| `UNITY_WINRT_10_0` | Defined on all scripts. |
| `UNITY_WSA_10_0` | Defined on all scripts. |
| `ENABLE_IL2CPP` | Defined on all scripts when using IL2CPP scripting backend. |
| `WINDOWS_UWP` | Defined on all scripts when building for UWP. |
| `ENABLE_WINMD_SUPPORT` | Defined on all scripts when building for UWP. |

## Additional resources

- [Conditional compilation](platform-dependent-compilation.md)
- [Custom scripting symbols](custom-scripting-symbols.md)
- [Microsoft documentation on C# preprocessor directives](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/preprocessor-directives)
