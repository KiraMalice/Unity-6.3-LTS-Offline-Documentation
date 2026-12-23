---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Scene-handle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Scene-handle.html"
source_sha256: a8ecf241da7ca2eb8c2982544c5997287b251a3df4fb2e82324aa84d9ea4b7e0
---

# [Scene](SceneManagement.Scene.md).handle

## Declaration

```csharp
public SceneManagement.SceneHandle handle;
```

### Description

A unique identifier for a loaded scene.

The identifier is only valid for referring to a loaded scene, and is not persistent. The same scene will have different identifiers after being reloaded, and across different engine sessions.  
  
Additional resources: [Scene.isLoaded](SceneManagement.Scene-isLoaded.md).
