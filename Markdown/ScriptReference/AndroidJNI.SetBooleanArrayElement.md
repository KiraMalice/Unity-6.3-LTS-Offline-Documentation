---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetBooleanArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetBooleanArrayElement.html"
source_sha256: 619929f12b2989492abb4056e4a4e2d9460e3be1e5116807e9aa37c0c239a5ba
---

# [AndroidJNI](AndroidJNI.md).SetBooleanArrayElement

## Declaration

```csharp
public static void SetBooleanArrayElement(IntPtr array,
int index,
bool val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The array of native booleans. |
| index | Index of the array element to set. |
| val | The value to set. |

### Description

Sets the boolean value of one element in a primitive array.

This function is a special case of SetBooleanArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)

---

## Declaration

```csharp
Obsolete 


public static void SetBooleanArrayElement(IntPtr array,
int index,
byte val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| array | The array of native booleans. |
| index | Index of the array element to set. |
| val | The value to set - for 'true' use 1, for 'false' use 0. |

### Description

Sets the boolean value of one element in a primitive array.

This function is a special case of SetBooleanArrayRegion(), called with region size set to 1.  
  
This overload is obsolete. Use the overload that takes the bool `val` parameter instead.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
