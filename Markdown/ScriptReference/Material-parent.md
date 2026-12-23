---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-parent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-parent.html"
source_sha256: 1b7c201d20e3b2866da10351a1b2fbdd5f99c556dee4e69bb53ff8f771c4d9eb
---

# [Material](Material.md).parent

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Material parent;
```

### Description

Parent of this material.

Materials with a non null parent are referred to as material variants.  
  
Material variants will inherit all their properties from their parent, and can override them on a per property basis. Changing the value of a property of a material will therefore impact all variants below in the hierarchy.  
  
This property is only available in the Editor, in a built project all material hierarchies are flattened.  
  
Additional resources: [Material.IsChildOf](Material.IsChildOf.md), [Material.IsPropertyOverriden](Material.IsPropertyOverriden.md), [Material.IsPropertyLocked](Material.IsPropertyLocked.md).

```csharp
using UnityEngine;
using UnityEditor;

public class Example : MonoBehaviour
{
#if UNITY_EDITOR
    [MenuItem("GameObject/Create Material Variant")]
    static void DuplicateMaterial()
    {
        Material selected = Selection.activeObject as Material;
        if (selected == null)
            return;

        // Create a material variant from selected material
        // And override it's color to red
        Material material = new Material(selected);
        material.parent = selected;
        material.color = Color.red;

        AssetDatabase.CreateAsset(material, "Assets/" + selected.name + " Variant.mat");
    }
#endif
}
```
