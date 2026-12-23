---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformIcon-kind.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformIcon-kind.html"
source_sha256: 71f158ef8f85f8c2193a0a0a8e7885fc1bbd5b0c686c38f6ae48b71ee3469cdf
---

# [PlatformIcon](PlatformIcon.md).kind

## Declaration

```csharp
public PlatformIconKind kind;
```

### Description

The [PlatformIconKind](PlatformIconKind.md) is specific to the target platform.

The icon kind defines various meta information about the icon slot such as the required layer count. Specific icon kinds can be found in platform extension namespaces. Currently only iOS, Android and AppleTV support icon kinds, which can be found in:  
UnityEditor.Android.AndroidPlatformIconKind  
UnityEditor.iOS.iOSPlatformIconKind  
UnityEditor.AppleTV.AppleTVPlatformIconKind
