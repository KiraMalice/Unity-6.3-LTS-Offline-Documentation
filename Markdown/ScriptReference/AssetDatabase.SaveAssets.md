---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.SaveAssets.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.SaveAssets.html"
source_sha256: 58744c6d8f97e54ea2fd89925170e18ffe5b480f59053f054d7125363e3ef8dd
---

# [AssetDatabase](AssetDatabase.md).SaveAssets

## Declaration

```csharp
public static void SaveAssets();
```

### Description

Writes all unsaved asset changes to disk.

Identical to EditorApplication.SaveAssets except not permitted to be called during serialization.  
  
When calling this function, [AssetModificationProcessor.OnWillSaveAssets](AssetModificationProcessor.OnWillSaveAssets.md) will be invoked, allowing you to override which files are saved to disk.  
  
EditorApplication.SaveAssets will be deprecated in a future release. Please use [SaveAssets](AssetDatabase.SaveAssets.md) to maintain future compatibility.

```csharp
using UnityEngine;
using UnityEditor;
using System.Text;

public class SaveAssetsExample : MonoBehaviour
{
    [MenuItem("APIExamples/SaveAssets")]
    static void AssetsToBeSaved()
    {
        Color[] colorList = new[] { Color.red, Color.green, Color.blue, Color.black, Color.gray };

        for (int i = 0; i < colorList.Length; ++i)
        {
            Material material = new Material(Shader.Find("Specular"));
            var materialName = "material_" + i + ".mat";
            AssetDatabase.CreateAsset(material, "Assets/Artifacts/" + materialName);

            material.SetColor("_Color", colorList[i]);
        }

        AssetDatabase.SaveAssets();
    }
}

public class OutputListOfFilesToSave : UnityEditor.AssetModificationProcessor
{
    //Will be invoked once for each call to CreateAsset()
    //and once for calling AssetDatabase.SaveAssets()
    static string[] OnWillSaveAssets(string[] paths)
    {
        Debug.Log("OnWillSaveAssets invoked");

        StringBuilder assetsToBeSaved = new StringBuilder();
        assetsToBeSaved.AppendLine();

        foreach (string path in paths)
        {
            assetsToBeSaved.Append(path);
            assetsToBeSaved.AppendLine();
        }

        Debug.Log("Assets to be saved:" + assetsToBeSaved.ToString());

        return paths;
    }
}
```
