---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClusterNetwork-isDisconnected.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClusterNetwork-isDisconnected.html"
source_sha256: 543196a5b0cd937aad9bb550ce066e8b6b025d55d2ef115280ccd89bdb20171c
---

**Method group is Obsolete**

# [ClusterNetwork](ClusterNetwork.md).isDisconnected

## Declaration

```csharp
Obsolete 

public static bool isDisconnected;
```

### Description

Check whether the current instance is disconnected from the cluster network.

A **client node** is disconnected when it fails to receive a signal within a timeout period while a **master node** is disconnected when it fails to receive a signal from all its client nodes within a timeout period. Note that a disconnected instance continues running and does not terminate itself.
