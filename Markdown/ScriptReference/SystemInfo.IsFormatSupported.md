---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.IsFormatSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.IsFormatSupported.html"
source_sha256: 5f495555c42591247d1654b625485e95ea9784619db34d290c5bf11d5aeb470c
---

# [SystemInfo](SystemInfo.md).IsFormatSupported

## Declaration

```csharp
public static bool IsFormatSupported(Experimental.Rendering.GraphicsFormat format,
Experimental.Rendering.GraphicsFormatUsage usage);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | The [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) format to look up. |
| usage | The [GraphicsFormatUsage](Experimental.Rendering.GraphicsFormatUsage.md) usage to look up. |

### Returns

**bool**
Returns true if the format is supported for the specific usage. Returns false otherwise.

### Description

Verifies that the specified graphics format is supported for the specified usage.

If a specific usage is not supported by a format, the operation will fail.  
  
Additional resources: [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) enum and [GraphicsFormatUsage](Experimental.Rendering.GraphicsFormatUsage.md) flags.

---

## Declaration

```csharp
Obsolete 


public static bool IsFormatSupported(Experimental.Rendering.GraphicsFormat format,
FormatUsage usage);
```

### Description

Obsolete. Use the overload with a [GraphicsFormatUsage](Experimental.Rendering.GraphicsFormatUsage.md) parameter instead.
