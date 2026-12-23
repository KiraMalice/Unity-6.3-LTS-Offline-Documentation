---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-extraUserProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-extraUserProperties.html"
source_sha256: cf065659740e073f12eab4f2f93651b6f7fa07dd600381fafea0d91c058bc500
---

# [ModelImporter](ModelImporter.md).extraUserProperties

## Declaration

```csharp
public string[] extraUserProperties;
```

### Description

A list of default FBX properties to treat as user properties during OnPostprocessGameObjectWithUserProperties.

Specify the names of default FBX properties to be consider as extra user properties to pass to [AssetPostprocessor.OnPostprocessGameObjectWithUserProperties](AssetPostprocessor.OnPostprocessGameObjectWithUserProperties.md).

```csharp
using UnityEditor;
using UnityEngine;

public class MyPostProcessor : AssetPostprocessor
{
    public override uint GetVersion() => 1;

    //Adding 1 FBX default properties to be considered as UserProperties + 1 not existing in the imported FBX
    private void OnPreprocessModel()
    {
        string[] extraUserPropertyNames =
        {
            "currentUVSet",
            "MyNonFbxDefaultProperty"
        };
        ((ModelImporter)assetImporter).extraUserProperties = extraUserPropertyNames;
    }

    //Importing a FBX with a user defined Property "MyDefinedProperty"
    private void OnPostprocessGameObjectWithUserProperties(GameObject go, string[] propNames, object[] values)
    {
        foreach (var propName in propNames)
        {
            Debug.Log(propName);
        }
    }

    // Will display :
    //  currentUVSet
    //  MyDefinedProperty
}
```
