---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.ReinterpretStore.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.ReinterpretStore.html"
source_sha256: d4eb15af79a1814de85f84a8612fd7510e4dbd9664a5b3277955bcd585cfd164
---

# [NativeArray<T0>](Unity.Collections.NativeArray_1.md).ReinterpretStore

## Declaration

```csharp
public void ReinterpretStore(int destIndex,
U data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| destIndex | Index in the underlying array where the data is to be stored. |
| data | The data to store. |

### Description

Reinterpret and store data starting at underlying index as a different type.
