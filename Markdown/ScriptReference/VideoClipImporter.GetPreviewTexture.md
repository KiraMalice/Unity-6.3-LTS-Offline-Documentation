---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VideoClipImporter.GetPreviewTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VideoClipImporter.GetPreviewTexture.html"
source_sha256: a29251a2aa01670df655841f35ec2d3b40f4f931cdcb9448dd45b74b77a4260c
---

# [VideoClipImporter](VideoClipImporter.md).GetPreviewTexture

## Declaration

```csharp
public Texture GetPreviewTexture();
```

### Returns

**Texture**
Texture containing the current frame.

### Description

Returns a texture with the transcoded clip's current frame.
Returns frame 0 when not playing, and frame at current time when playing.
