---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-enableTextureStreamingInEditMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-enableTextureStreamingInEditMode.html"
source_sha256: 86018fc54511742708414a6acb0b7453bb8c288b4a2967803cc9de6af02ee7b3
---

# [EditorSettings](EditorSettings.md).enableTextureStreamingInEditMode

## Declaration

```csharp
public static bool enableTextureStreamingInEditMode;
```

### Description

Enable texture mipmap streaming system when in Edit Mode.

Texture mipmap streaming only loads the texture mipmaps required by active cameras in the Scene. During Edit mode, some mipmaps will be discarded from memory.
