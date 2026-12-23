---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetFloatArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetFloatArrayElement.html"
source_sha256: b7f0feeddde8945e68ab69c1d4970d7e2dd9b45b07156d4658922be31ce6afd4
---

# [AndroidJNI](AndroidJNI.md).GetFloatArrayElement

## Declaration

```csharp
public static float GetFloatArrayElement(IntPtr array,
int index);
```

### Description

Returns the value of one element of a primitive array.

This function is a special case of GetFloatArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
