---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetShortArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetShortArrayElement.html"
source_sha256: 05a6d2f034b6d030353f8bd488d57e6fc1a5096c4a8e181ec79dff81cc01d22d
---

# [AndroidJNI](AndroidJNI.md).SetShortArrayElement

## Declaration

```csharp
public static void SetShortArrayElement(IntPtr array,
int index,
short val);
```

### Description

Sets the short value of one element in a primitive array.

This function is a special case of SetShortArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
