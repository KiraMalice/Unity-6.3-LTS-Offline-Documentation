---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.InstanceIDsToValidArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.InstanceIDsToValidArray.html"
source_sha256: eed7b887315efa577dcdd85ffcc9d229de6466702f570df1bb3fa1776f78ea3d
---

# [Resources](Resources.md).InstanceIDsToValidArray

## Declaration

```csharp
Obsolete 


public static void InstanceIDsToValidArray(NativeArray<int> instanceIDs,
NativeArray<bool> validArray);
```

## Declaration

```csharp
public static void InstanceIDsToValidArray(ReadOnlySpan<int> instanceIDs,
Span<bool> validArray);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceIDs | IDs of Object instances. |
| validArray | Array of bools indicating whether a given instance ID corresponds to a valid Object. |

### Description

Translates an array of instance IDs to an array of bools indicating whether a given instance ID from **instanceIDs** corresponds to a valid Object in memory. The Object could have been deleted or not loaded into memory yet.

**instanceIDs** and **validArray** must be of the same length. The value at each index in **validArray** corresponds with the instance ID at the same index in **instanceIDs**.
