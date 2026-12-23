---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-videoVerticallyMirrored.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-videoVerticallyMirrored.html"
source_sha256: a8c9d7af676771bd1b89a99a6088385adce5c71475cc9ab5979cf8ea525f0e49
---

# [WebCamTexture](WebCamTexture.md).videoVerticallyMirrored

## Declaration

```csharp
public bool videoVerticallyMirrored;
```

### Description

Returns if the texture image is vertically flipped.

Please note, that this will query platform-specific part, which might be not ready before actual video feed started; so it is not enough to call it once after play.
