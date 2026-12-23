---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.TypeUtility.InstantiateArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.TypeUtility.InstantiateArray.html"
source_sha256: bed24b3cebfdd8c4c181b7a2a596d02898c9d4df7690a4fc645c2880c96b0e39
---

# [TypeUtility](Unity.Properties.TypeUtility.md).InstantiateArray

## Declaration

```csharp
public static TArray InstantiateArray(int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| count | The size of the array to instantiate. |

### Returns

**TArray**
The array newly created array.

### Description

Creates a new instance of an array with the given count.

---

## Declaration

```csharp
public static TArray InstantiateArray(Type derivedType,
int count);
```

### Parameters

| Parameter | Description |
| --- | --- |
| derivedType | The type we want to create a new instance of. |
| count | The size of the array to instantiate. |

### Returns

**TArray**
The array newly created array.

### Description

Creates a new instance of an array with the given type and given count.
