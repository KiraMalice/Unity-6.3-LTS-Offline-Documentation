---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.Scene-operator_eq.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.Scene-operator_eq.html"
source_sha256: 8bf06eb3a2fdb7ce1415dacfc48d1c305fe3b00872b17298a8dc5f1c5ce61f3f
---

# [Scene](SceneManagement.Scene.md).operator ==

## Declaration

```csharp
public static bool operator ==(SceneManagement.Scene lhs,
SceneManagement.Scene rhs);
```

### Description

Returns true if the Scenes are equal.

When a scene is loaded into memory, it can be referenced with a Scene struct. The equality operator checks if two Scene structs refer to the same scene in memory.
