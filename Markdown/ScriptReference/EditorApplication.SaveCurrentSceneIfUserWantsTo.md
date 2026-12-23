---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorApplication.SaveCurrentSceneIfUserWantsTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorApplication.SaveCurrentSceneIfUserWantsTo.html"
source_sha256: dc6555443e4a84f37d0f88cd0dbe4e0528fad0bd6297801c4dab258b7862d120
---

**Method group is Obsolete**

# [EditorApplication](EditorApplication.md).SaveCurrentSceneIfUserWantsTo

## Declaration

```csharp
Obsolete 


public static bool SaveCurrentSceneIfUserWantsTo();
```

### Description

Ask the user if they want to save the open Scene.

You might want to call this before opening another Scene or creating a new Scene.
A return value of true indicates that you may continue.
A return value of false indicates that the user cancelled the operation and you should not Open another Scene.
