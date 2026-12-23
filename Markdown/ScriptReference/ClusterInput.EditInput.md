---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClusterInput.EditInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClusterInput.EditInput.html"
source_sha256: 31ac6ab99d31810c6211597a17a26da9277e31969eef4e0816c7e2552953343c
---

**Method group is Obsolete**

# [ClusterInput](ClusterInput.md).EditInput

## Declaration

```csharp
Obsolete 


public static bool EditInput(string name,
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
| type | Type of the ClusterInputType as follow. |

### Description

Edit an input entry which added via ClusterInput.AddInput.

This function is not able to edit persistent input entry defined at “Project Setting > Cluster Input”.  
  
Additional resources:ClusterInput.AddInput.
