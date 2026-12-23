---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Device.SystemInfo.IsFormatSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Device.SystemInfo.IsFormatSupported.html"
source_sha256: a0e7c42784a8d6a66c44c5ab98927ea54238c5a2c13b5044b4b255fa9b8196f7
---

# [SystemInfo](Device.SystemInfo.md).IsFormatSupported

## Declaration

```csharp
public static bool IsFormatSupported(Experimental.Rendering.GraphicsFormat format,
Experimental.Rendering.GraphicsFormatUsage usage);
```

### Description

This has the same functionality as [SystemInfo.IsFormatSupported](SystemInfo.IsFormatSupported.md) and also mimics platform-specific behavior in the Unity Editor.

---

## Declaration

```csharp
Obsolete 


public static bool IsFormatSupported(Experimental.Rendering.GraphicsFormat format,
FormatUsage usage);
```

### Description

Obsolete. Use the overload with a [GraphicsFormatUsage](Experimental.Rendering.GraphicsFormatUsage.md) parameter instead.
