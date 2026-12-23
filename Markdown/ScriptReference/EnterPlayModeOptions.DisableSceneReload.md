---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EnterPlayModeOptions.DisableSceneReload.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EnterPlayModeOptions.DisableSceneReload.html"
source_sha256: d95a279d13c16597bd90f790961c90b2ad4edc255cbd705fdd5a7eac5427e9ea
---

# [EnterPlayModeOptions](EnterPlayModeOptions.md).DisableSceneReload

## Declaration

```csharp

```

### Description

When Scene Reload is disabled, Unity resets the Scene state and emulates all of the required post-processor calls when entering Play Mode, instead of reloading the whole Scene. This makes it quicker to switch to Play Mode, because there's no need to destroy, create and awaken all the Scene objects, and serialize and deserialize the Scene from disk.
