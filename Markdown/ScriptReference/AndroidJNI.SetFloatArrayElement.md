---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetFloatArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetFloatArrayElement.html"
source_sha256: 0497ca6508c2126fa678db8f9786a7c195eca6f5af300d9e291f044f166c4129
---

# [AndroidJNI](AndroidJNI.md).SetFloatArrayElement

## Declaration

```csharp
public static void SetFloatArrayElement(IntPtr array,
int index,
float val);
```

### Description

Sets the float value of one element in a primitive array.

This function is a special case of SetFloatArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
