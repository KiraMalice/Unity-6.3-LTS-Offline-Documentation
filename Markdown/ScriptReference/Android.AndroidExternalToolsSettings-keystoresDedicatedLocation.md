---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Android.AndroidExternalToolsSettings-keystoresDedicatedLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Android.AndroidExternalToolsSettings-keystoresDedicatedLocation.html"
source_sha256: 331bb2d512d7aae439c330f7089275c71a5a73f13fe0bb06dc5ce4dfef87ece8
---

# [AndroidExternalToolsSettings](Android.AndroidExternalToolsSettings.md).keystoresDedicatedLocation

## Declaration

```csharp
public static string keystoresDedicatedLocation;
```

### Description

Path to a location dedicated to keystores for signing Android applications.

Additional resources: [Create a new keystore](../Manual/android-keystore-create.md)

```csharp
using System.IO;
using UnityEngine;
using UnityEditor;
using UnityEditor.Android;

public class KeystoresDedicatedLocationSample
{
    [MenuItem("Build/Set Custom Keystores Location")]
    public static void SetKeystoresLocation()
    {
        // Example custom location. Replace this with the actual path.
        string customPath = "/path/to/your/keystores";

        // Validate the directory before setting it
        if (Directory.Exists(customPath))
        {
            AndroidExternalToolsSettings.keystoresDedicatedLocation = customPath;
            Debug.Log($"Custom Keystores Location set to: {AndroidExternalToolsSettings.keystoresDedicatedLocation}");
        }
        else
        {
            Debug.LogError($"Invalid Keystores Location. Directory does not exist: {customPath}");
        }
    }

    [MenuItem("Build/Get Current Keystores Location")]
    public static void GetKeystoresLocation()
    {
        // Retrieve the currently configured location of the keystores
        string currentLocation = AndroidExternalToolsSettings.keystoresDedicatedLocation;
        
        Debug.Log($"Current Keystores Location: {currentLocation}");
    }
}
```
