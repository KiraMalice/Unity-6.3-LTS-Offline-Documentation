---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidProjectFiles.GetData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidProjectFiles.GetData.html"
source_sha256: 83c66f900a17d18b22a2f14c9fe1410e52bc77a545d6f8ed85daeb3720306659
---

# [AndroidProjectFiles](Android.AndroidProjectFiles.md).GetData

## Declaration

```csharp
public string GetData(string key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | Data key. |
| value | Data value as string. |

### Description

Gets data that was set in the Setup method.

This method is used to get data from the Unity Editor by setting it in the `Setup` method.  
  
 If data with the the given key does not exist, Unity throws an error.

---

## Declaration

```csharp
public T GetData(string key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | Data key. |
| value | Serializable object. |

### Description

Gets data that was set in the Setup method.

This method is used to get data from the Unity Editor by setting it in the `Setup` method.  
  
 If data with the the given key does not exist, Unity throws an error.

```csharp
using System.IO;
using UnityEngine;
using UnityEditor;
using UnityEditor.Android;
using Unity.Android.Gradle.Manifest;

public class ModifyProjectScript : AndroidProjectFilesModifier
{    
    // Define the path to the Android Manifest file
    private string _myLibAndroidManifest = Path.Combine("unityLibrary", "customPlugin", "AndroidManifest.xml");

    // Configure the required settings/outputs to modify the Android project files
    public override AndroidProjectFilesModifierContext Setup()
    {
        var projectFilesContext = new AndroidProjectFilesModifierContext();

        // Set data example
        projectFilesContext.SetData("companyName", PlayerSettings.companyName);

        // Add the Android manifest file to the outputs
        projectFilesContext.Outputs.AddManifestFile(_myLibAndroidManifest);

        return projectFilesContext;
    }

    //  Modify the Android project files
    public override void OnModifyAndroidProjectFiles(AndroidProjectFiles projectFiles)
    {
        // GetData example
        var companyName = projectFiles.GetData("companyName");
        Debug.Log($"Modifying Gradle files for {companyName}");

        // Create metadata for the company name
        var companyMeta = new MetaData();
        companyMeta.Attributes.Name.Set("Company Name:");
        companyMeta.Attributes.Value.Set(companyName);

        // Create Android manifest file and add metadata
        var androidManifest = new AndroidManifestFile();
        androidManifest.Manifest.Application.MetaDataList.AddElement(companyMeta);

        // Set the manifest file
        projectFiles.SetManifestFile(_myLibAndroidManifest, androidManifest);
    }
}
```
