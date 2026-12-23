---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeUtility.TryInstantiateArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeUtility.TryInstantiateArray.html"
source_sha256: 273615c60cfba33f238e1cd48d737bee7089436ef0a5962a1a4ea91ccb451eb4
---

# [TypeUtility](Unity.Properties.TypeUtility.md).TryInstantiateArray

## Declaration

```csharp
public static bool TryInstantiateArray(int count,
out TArray instance);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | The count the array should have. |
| instance | When this method returns, contains the created instance, if type instantiation succeeded; otherwise, the default value for `TArray`. |

### Returns

**bool**
`true` if the type was instantiated; otherwise, `false`.

### Description

Tries to create a new instance of an array with the given count.
