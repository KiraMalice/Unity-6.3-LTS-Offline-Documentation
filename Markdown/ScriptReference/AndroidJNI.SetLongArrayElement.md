---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetLongArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetLongArrayElement.html"
source_sha256: 7a08da3cd1716a1db0afd96035719507fa4c983457e4d39cd801091081b6b7c4
---

# [AndroidJNI](AndroidJNI.md).SetLongArrayElement

## Declaration

```csharp
public static void SetLongArrayElement(IntPtr array,
int index,
long val);
```

### Description

Sets the long value of one element in a primitive array.

This function is a special case of SetLongArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
