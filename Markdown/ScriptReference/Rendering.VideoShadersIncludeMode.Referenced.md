---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.VideoShadersIncludeMode.Referenced.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.VideoShadersIncludeMode.Referenced.html"
source_sha256: e9ec647f640f14e8d5b0d756a1b9948e1fcf6fa33e576935798ad0e6d89ff302
---

# [VideoShadersIncludeMode](Rendering.VideoShadersIncludeMode.md).Referenced

## Declaration

```csharp

```

### Description

Include video shaders in builds when referenced by scenes.

If a [VideoPlayer](Video.VideoPlayer.md) or [VideoClip](Video.VideoClip.md) is in a scene, video shaders are included in the build.  
  
**Note:** Class references are not inspected during the build. If you create a [VideoPlayer](Video.VideoPlayer.md) through scripting and you are not using a [VideoClip](Video.VideoClip.md), use the [VideoShadersIncludeMode.Always](Rendering.VideoShadersIncludeMode.Always.md) mode.
