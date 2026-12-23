---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClusterInput.AddInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClusterInput.AddInput.html"
source_sha256: 2cf00544e2e6d41f902a773c2b7ef367757432c32013454b4e65d9aa7c8d97e2
---

**Method group is Obsolete**

# [ClusterInput](ClusterInput.md).AddInput

## Declaration

```csharp
Obsolete 


public static bool AddInput(string name,
string deviceName,
string serverUrl,
int index,
ClusterInputType type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the input entry. This has to be unique. |
| deviceName | Device name registered to VRPN server. |
| serverUrl | URL to the vrpn server. |
| index | Index of the Input entry, refer to vrpn.cfg if unsure. |
| type | Type of the input. |

### Returns

**bool**
True if the operation succeed.

### Description

Add a new VRPN input entry.

The parameters are identical to how you add a input via “Project Setting > Cluster Input”. Input entry added via this method only valid for the lifetime of the application session. The added entry will not persist like those you added via the “Project Setting > Cluster Input”.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void AddNewClusterInputEntry()
    {
        // Add a new entry named "new_button_1". Which is a mouse connected to VRPN at localhost.
        ClusterInput.AddInput("new_button_1", "mouse_0", "localhost", 0, ClusterInputType.Button);
    }
}
```

Additional resources:ClusterInput.EditInput.
