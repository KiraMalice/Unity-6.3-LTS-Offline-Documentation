---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-objects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-objects.html"
source_sha256: b62bd31da9b4c6e5ce563c282c9d0e603ecedad7b731a1ee8c45dc924c3035d1
---

# [Selection](Selection.md).objects

## Declaration

```csharp
public static Object[] objects;
```

### Description

The actual unfiltered selection from the Scene.

All objects will be returned, including assets in projects. You can also assign objects to the selection.  
  
Additional resources: Selection.instanceIDs.  
  
![](../../StaticFiles/ScriptRefImages/SelectAllOfTag.png)  
*Scriptable Wizard that lets you select GameObjects by their tag.*

```csharp
using UnityEngine;
using UnityEditor;

class SelectAllOfTag : ScriptableWizard
{
    public string tagName = "ExampleTag";

    [MenuItem("Example/Select All of Tag...")]
    static void SelectAllOfTagWizard()
    {
        ScriptableWizard.DisplayWizard(
            "Select All of Tag...",
            typeof(SelectAllOfTag),
            "Make Selection");
    }

    void OnWizardCreate()
    {
        GameObject[] gos = GameObject.FindGameObjectsWithTag(tagName);
        Selection.objects = gos;
    }
}
```
