---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.GetCompatibleFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.GetCompatibleFormat.html"
source_sha256: c8a18deb4bb0947f72f9f3eb4d374360a7ff3dd237c6c1f4ef1ed07f395b5e7d
---

# [SystemInfo](SystemInfo.md).GetCompatibleFormat

## Declaration

```csharp
public static Experimental.Rendering.GraphicsFormat GetCompatibleFormat(Experimental.Rendering.GraphicsFormat format,
Experimental.Rendering.GraphicsFormatUsage usage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | The [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) format to look up. |
| usage | The [GraphicsFormatUsage](Experimental.Rendering.GraphicsFormatUsage.md) usage to look up. |

### Returns

**GraphicsFormat**
Returns a format supported by the platform. If no equivalent or compatible format is supported, the function returns GraphicsFormat.None.

### Description

Returns a format supported by the platform for the specified usage.

If the platform supports the specified format for the usage, this method returns the input format. Otherwise, the method searches for a supported format with similar properties to the input format. If the platform doesn't support any similar format, the method returns a fallback format. For example, if the input format is a compressed format that isn't supported, the function returns an uncompressed equivalent format. If the platform doesn't support any equivalent or compatible fallback formats, this method returns GraphicsFormat.None.  
  
Additional resources: [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) enum and [GraphicsFormatUsage](Experimental.Rendering.GraphicsFormatUsage.md) flags.

---

## Declaration

```csharp
Obsolete 


public static Experimental.Rendering.GraphicsFormat GetCompatibleFormat(Experimental.Rendering.GraphicsFormat format,
FormatUsage usage);
```

### Description

Obsolete. Use the overload with a [GraphicsFormatUsage](Experimental.Rendering.GraphicsFormatUsage.md) parameter instead.
