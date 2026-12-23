---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Device-systemVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Device-systemVersion.html"
source_sha256: 886ffb3416177b559a544ac224d613542548d903b6738322f78f83ac3577c9d7
---

# [Device](iOS.Device.md).systemVersion

## Declaration

```csharp
public static string systemVersion;
```

### Description

The version of the operating system currently running on the device.

iOS version as a string: major.minor or major.minor.patch (for example, "14.0", "8.0.2"). Use System.Version or Version.TryParse for comparison.

```csharp
using UnityEngine;
using UnityEngine.iOS;

public class SystemVersionExample : MonoBehaviour
{
    bool allowFeature = true;

    void Start()
    {
        // Get the iOS version of the device this is running on
        string systemVersion = Device.systemVersion;

        // Separate the version string to major and minor version numbers
        string[] separatedVersion = systemVersion.Split('.');

        // Parse the major version number to an integer that can be used for comparison
        int majorVersion = int.Parse(separatedVersion[0]);

        // Check if major version number of the device this is running on is below iOS 12
        if (majorVersion < 12)
        {
            // Log a message and disable the version-specific features.
            Debug.Log("Sorry, this amazing feature requires iOS 12 and above to work. Please update your iOS version.");
            allowFeature = false;
        }
    }
}
```
