---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GenericBindingUtility.SetValues.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GenericBindingUtility.SetValues.html"
source_sha256: 8b40e1e24791153f2f5a22934e4a5f3324151db5a80c9fb5fcdfd458c807b031
---

# [GenericBindingUtility](Animations.GenericBindingUtility.md).SetValues

## Declaration

```csharp
public static void SetValues(NativeArray<BoundProperty> boundProperties,
NativeArray<float> values);
```

## Declaration

```csharp
public static void SetValues(NativeArray<BoundProperty> boundProperties,
NativeArray<int> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| boundProperties | The list of [BoundProperty](Animations.BoundProperty.md) to set the values for. |
| values | The list of float or integer values to set. |

### Description

Sets the float or integer value for each [[BoundProperty].

This method throws an ArgumentException if the NativeArray is not yet created.  
  
This method throws an ArgumentException if the indices list does not match the length of the boundProperties list.

---

## Declaration

```csharp
public static void SetValues(NativeArray<BoundProperty> boundProperties,
NativeArray<int> indices,
NativeArray<float> values);
```

## Declaration

```csharp
public static void SetValues(NativeArray<BoundProperty> boundProperties,
NativeArray<int> indices,
NativeArray<int> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| boundProperties | The list of [BoundProperty](Animations.BoundProperty.md) to set the values for. |
| indices | The list of indices where each [BoundProperty](Animations.BoundProperty.md) value will be read. |
| values | The list of float or integer values. |

### Description

Sets the float/integer values for each [[BoundProperty] and uses the value at the index define in indices.

This method throws an ArgumentException if the NativeArray is not yet created.  
  
This method throws an ArgumentException if the indices list does not match the length of the boundProperties list.  
  
This method throws an IndexOutOfRangeException if an index in the indices list is out of range.
