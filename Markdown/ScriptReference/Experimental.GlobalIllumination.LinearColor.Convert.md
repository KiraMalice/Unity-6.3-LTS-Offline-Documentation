---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GlobalIllumination.LinearColor.Convert.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GlobalIllumination.LinearColor.Convert.html"
source_sha256: 004c8c043220c624d5661affe8459b0ed55cc3e390e78e20913d4c0045aac9ce
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [LinearColor](Experimental.GlobalIllumination.LinearColor.md).Convert

## Declaration

```csharp
public static Experimental.GlobalIllumination.LinearColor Convert(Color color,
float intensity);
```

### Parameters

| Parameter | Description |
| --- | --- |
| color | Light color. |
| intensity | Light intensity. |

### Returns

**LinearColor**
Returns the normalized linear color value.

### Description

Converts a Light's color value to a normalized linear color value, automatically handling gamma conversion if necessary.
