---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.SupportsTextureFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.SupportsTextureFormat.html"
source_sha256: 2df051201d3d625f37809d9d9ed76ac32f8dbab99de1c586d54db5941c89b37b
---

# [SystemInfo](SystemInfo.md).SupportsTextureFormat

## Declaration

```csharp
public static bool SupportsTextureFormat(TextureFormat format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | The [TextureFormat](TextureFormat.md) format to look up. |

### Returns

**bool**
True if the format is supported.

### Description

Is texture format supported on this device?

It is good practice to check that the device supports a texture format before using it.  
  
Additional resources: [TextureFormat](TextureFormat.md) enum.
