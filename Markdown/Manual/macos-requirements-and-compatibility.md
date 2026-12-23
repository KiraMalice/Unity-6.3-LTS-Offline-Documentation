---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/macos-requirements-and-compatibility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/macos-requirements-and-compatibility.html"
source_sha256: bc747a07765a8061847fba01a8f0cde041815b923bd0402a62614655599e354b
---

# macOS requirements and compatibility

Learn about the system requirements and compatibility information for macOS.

**Note**: For information on requirements for all supported platforms, refer to [System requirements](system-requirements.md).

## macOS version support

Unity supports macOS Monterey 12 and later.

## CPU support

The following CPU architectures are supported when developing for macOS:

- Apple Silicon
- x64 architecture with SSE2 instruction set support

**Note**: Apple is deprecating Rosetta, the translation layer that runs Intel (x64) applications on Apple silicon. To keep your application compatible with future versions of macOS, build for Apple silicon or create a Universal binary instead of an Intel 64-bit build. For more information, refer to [Apple Rosetta deprecation and your Mac Intel-based games](https://discussions.unity.com/t/apple-rosetta-deprecation-and-your-mac-intel-based-games-what-to-do-and-when/1724774).

## Graphics API support

Unity supported macOS devices support the [Metal](https://developer.apple.com/documentation/metal) (Apple Developer) graphics API. For more information, refer to [Metal requirements and compatibility](metal-requirements-and-compatibility.md).

## Requirements and limitations

The IL2CPP scripting backend requires [Xcode](https://developer.apple.com/xcode/) (Apple Developer) when developing for macOS.

## Additional resources

- [System requirements](system-requirements.md)
- [Metal requirements and compatibility](metal-requirements-and-compatibility.md)
