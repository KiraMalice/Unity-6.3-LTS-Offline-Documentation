---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.DesiredWorkerCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.DesiredWorkerCount.html"
source_sha256: 3f653fdfdfd0b158b69923be0e69e649ab0d5841e6fb0d61124e64f22cd6d3af
---

# [AssetDatabase](AssetDatabase.md).DesiredWorkerCount

## Declaration

```csharp
public static int DesiredWorkerCount;
```

### Description

The number of import worker processes the asset pipeline aims to maintain during an Asset Database refresh.

The asset pipeline moves the number of running worker processes toward this value when possible, so the number of processes that actually run can be higher or lower. To make Unity start or shut down worker processes immediately, call [AssetDatabase.ForceToDesiredWorkerCount](AssetDatabase.ForceToDesiredWorkerCount.md).  
  
Worker processes only import assets when the Asset Database refreshes out of process. For more information, refer to [AssetDatabase.ActiveRefreshImportMode](AssetDatabase.ActiveRefreshImportMode.md).  
  
The default value comes from the  [\_\_Desired Import Worker Count\_\_ setting](../Manual/class-EditorManager.md), which Unity calculates for a new project as a percentage of the logical CPU cores on the system. The `-desiredWorkerCount` command line argument overrides that setting.  
  
Unity applies this property to the current session only and doesn't save the value.
