---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Scene.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Scene.IsValid.html"
source_sha256: 32caa0f531adde7713a81f0ea478c4a177f20be80b0b7a56d6df570431602148
---

# [Scene](SceneManagement.Scene.md).IsValid

## Declaration

```csharp
public bool IsValid();
```

### Returns

**bool**
Whether this is a valid Scene.

### Description

Whether this is a valid Scene.
A Scene may be invalid if, for example, you tried to open a Scene that does not exist. In this case, the Scene returned from EditorSceneManager.OpenScene would return False for IsValid.
