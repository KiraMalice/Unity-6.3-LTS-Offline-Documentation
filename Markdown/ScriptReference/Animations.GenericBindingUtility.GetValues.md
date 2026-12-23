---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GenericBindingUtility.GetValues.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GenericBindingUtility.GetValues.html"
source_sha256: 8cdf45692482637da584949000b757a159e95a31c7a372673e4d4c013ac7de4c
---

# [GenericBindingUtility](Animations.GenericBindingUtility.md).GetValues

## Declaration

```csharp
public static void GetValues(NativeArray<BoundProperty> boundProperties,
NativeArray<float> values);
```

## Declaration

```csharp
public static void GetValues(NativeArray<BoundProperty> boundProperties,
NativeArray<int> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| boundProperties | The list of [BoundProperty](Animations.BoundProperty.md) to get the values from. |
| values | Returns the list of float or integer values. |

### Description

Retrieves the float or integer value for each [[BoundProperty].

This method throws an ArgumentException if the NativeArray is not yet created.  
  
This method throws an ArgumentException if the values list does not match the length of the boundProperties list.

---

## Declaration

```csharp
public static void GetValues(NativeArray<BoundProperty> boundProperties,
NativeArray<int> indices,
NativeArray<float> values);
```

## Declaration

```csharp
public static void GetValues(NativeArray<BoundProperty> boundProperties,
NativeArray<int> indices,
NativeArray<int> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| boundProperties | The list of [BoundProperty](Animations.BoundProperty.md) to get the values from. |
| indices | The list of indices where each [BoundProperty](Animations.BoundProperty.md) value will be written. |
| values | Returns the list of float or integer values. |

### Description

Retrieves the float or integer value for each [[BoundProperty] and writes the value at a different index specified by the indices list.

This method throws an ArgumentException if the NativeArray is not yet created.  
  
This method throws an ArgumentException if the indices list does not match the length of the boundProperties list.  
  
This method throws an IndexOutOfRangeException if an index in the indices list is out of range.
