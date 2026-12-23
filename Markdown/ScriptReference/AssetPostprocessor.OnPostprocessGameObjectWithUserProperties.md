---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnPostprocessGameObjectWithUserProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnPostprocessGameObjectWithUserProperties.html"
source_sha256: 342c9d8dbfceb92f1942a3151a98389ff5639ad2157e0849c1d60a02902389b7
---

# [AssetPostprocessor](AssetPostprocessor.md).OnPostprocessGameObjectWithUserProperties(GameObject,string[],object[])

## Declaration

```csharp

```

### Description

Gets called for each GameObject that had at least one user property attached to it in the imported file.

The second argument string array (propNames) contains all the names of the properties found.
The System.Object array (values) contains all the actual values. These can be of type string, Vector4, bool, Color, float, int.  
  
A typical use case for this feature is reading out "userdata" stored on objects in 3dmax/maya. Depending on what is written in the text userdata for an object, you could decide to postprocess your GameObject in different ways.  
  
For a detailed description of the stage when the function is invoked see [AssetPostprocessor](AssetPostprocessor.md).  
  
Please note that the GameObjects and Meshes only exist during the import and will be destroyed immediately afterwards.
This function is called before the final Prefab is created and before it is written to disk, thus you have full control over the generated game objects and components.
Any references to game objects or meshes will become invalid after the import has been completed. Thus it is not possible to create a new Prefab in a different file from OnPostprocessGameObjectWithUserProperties that references meshes in the imported fbx file.

```csharp
using UnityEngine;
using UnityEditor;
using System;
using System.Collections;

public class ExampleClass : AssetPostprocessor
{
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;
    public override uint GetVersion() { return k_Version; }

    void OnPostprocessGameObjectWithUserProperties(
        GameObject go,
        string[] propNames,
        System.Object[] values)
    {
        for (int i = 0; i < propNames.Length; i++)
        {
            string propName = propNames[i];
            System.Object value = (System.Object)values[i];

            Debug.Log("Propname: " + propName + " value: " + values[i]);

            if (value.GetType().ToString() == "System.Int32")
            {
                int myInt = (int)value;
                // do something useful
            }

            // etc...
        }
    }
}
```
