---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-enableTextureStreamingInPlayMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-enableTextureStreamingInPlayMode.html"
source_sha256: 8015e00a6a6a05c057123e70d9c4aa7243e1dd7fd2097fd150dca0622fdd6f87
---

# [EditorSettings](EditorSettings.md).enableTextureStreamingInPlayMode

## Declaration

```csharp
public static bool enableTextureStreamingInPlayMode;
```

### Description

Enable texture mipmap streaming system when in Play Mode.

Texture mipmap streaming only loads the texture mipmaps required by active cameras in the Scene. During Play mode, some mipmaps will be discarded from memory. This can slow down the process of switching back to Edit mode, as the high-resolution mipmaps are reloaded after Play mode is exited. Disabling the texture mipmap streaming system during Play mode speeds up the workflow for some Scenes. Alternatively enable texture streaming in Edit Mode as well as Play Mode.
