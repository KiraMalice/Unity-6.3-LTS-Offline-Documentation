---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.Provider.GetActiveConfigFields.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.Provider.GetActiveConfigFields.html"
source_sha256: 6b5803b7aace83009ab6e93983741d1533295ee8434dcf901749ab80541b2bd7
---

# [Provider](VersionControl.Provider.md).GetActiveConfigFields

## Declaration

```csharp
public static ConfigField[] GetActiveConfigFields();
```

### Description

Returns the configuration fields for the currently active version control plugin.

The task can be useful if, for example, you need to change the version control plugin's credentials.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

public class EditorScript : MonoBehaviour
{
    [MenuItem("Version Control/ConfigField")]
    public static void ExampleConfigField()
    {
        ConfigField[] exampleConfigField;
        exampleConfigField = Provider.GetActiveConfigFields();
        EditorUserSettings.SetConfigValue(exampleConfigField[0].name, "username2");
        Provider.UpdateSettings().Wait();
    }
}
```

The code above will fetch the currectly selected version control's config field names, change the first field to "username2" and update the version control settings.
