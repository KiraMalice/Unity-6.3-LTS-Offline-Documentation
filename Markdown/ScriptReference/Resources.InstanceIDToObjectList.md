---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.InstanceIDToObjectList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.InstanceIDToObjectList.html"
source_sha256: 727d32d0fde212e8b7e2b0274bad9667666eae71c71725cd8f55df54d952b00e
---

**Method group is Obsolete**

# [Resources](Resources.md).InstanceIDToObjectList

## Declaration

```csharp
Obsolete 


public static void InstanceIDToObjectList(NativeArray<int> instanceIDs,
List<Object> objects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceIDs | IDs of Object instances. |
| objects | List of resoved object references, **instanceIDs** and **objects** will be of the same length and in the same order, the list will be resized if needed. Missing objects will be null. |

### Description

Translates an array of instance IDs to a list of Object references.

This is similar to [InstanceIDToObject](Resources.InstanceIDToObject.md) but resolves several IDs at once.
