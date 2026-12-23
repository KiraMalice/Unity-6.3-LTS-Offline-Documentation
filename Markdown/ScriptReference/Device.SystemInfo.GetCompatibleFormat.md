---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Device.SystemInfo.GetCompatibleFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Device.SystemInfo.GetCompatibleFormat.html"
source_sha256: 80e70456b09ba223a339c6008a4544300b8449f471e0f3eadba255761e385034
---

# [SystemInfo](Device.SystemInfo.md).GetCompatibleFormat

## Declaration

```csharp
public static Experimental.Rendering.GraphicsFormat GetCompatibleFormat(Experimental.Rendering.GraphicsFormat format,
Experimental.Rendering.GraphicsFormatUsage usage);
```

### Description

This has the same functionality as [SystemInfo.GetCompatibleFormat](SystemInfo.GetCompatibleFormat.md) and also mimics platform-specific behavior in the Unity Editor.

---

## Declaration

```csharp
Obsolete 


public static Experimental.Rendering.GraphicsFormat GetCompatibleFormat(Experimental.Rendering.GraphicsFormat format,
FormatUsage usage);
```

### Description

Obsolete. Use the overload with a [GraphicsFormatUsage](Experimental.Rendering.GraphicsFormatUsage.md) parameter instead.
