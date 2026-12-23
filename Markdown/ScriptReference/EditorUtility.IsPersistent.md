---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.IsPersistent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.IsPersistent.html"
source_sha256: 3fab3dec030138cb4866b128a3da7c485aaed29fd07443dad441dd3a37c0f52f
---

# [EditorUtility](EditorUtility.md).IsPersistent

## Declaration

```csharp
public static bool IsPersistent(Object target);
```

### Description

Determines if an object is stored on disk.

Typically assets like Prefabs, textures, audio clips, animation clips, materials are stored on disk.  
  
Returns false if the object lives in the Scene. Typically this is a game object or component but
it could also be a material that was created from code and not stored in an asset but instead
stored in the Scene.

```csharp
using UnityEditor;
using UnityEngine;


// Tells if an Object is stored on disk or not.
public class PersistentInfo : EditorWindow
{
    [MenuItem("Examples/Object on Disk?")]
    static void CheckPersistent()
    {
        bool persistent = EditorUtility.IsPersistent(Selection.activeObject);
        Debug.Log(Selection.activeObject.name + ": " + (persistent ? "Stored on disk" : "Not on disk"));
    }

    [MenuItem("Examples/Object on Disk?", true)]
    static bool ValidateCheckPersistent()
    {
        return Selection.activeObject != null;
    }
}
```
