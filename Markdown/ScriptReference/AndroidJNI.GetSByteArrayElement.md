---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetSByteArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetSByteArrayElement.html"
source_sha256: 55edad2e7ad739fb160b3135d6c6d77cc7f7e3fe5de88bcf9f47e2bb3d61af73
---

# [AndroidJNI](AndroidJNI.md).GetSByteArrayElement

## Declaration

```csharp
public static sbyte GetSByteArrayElement(IntPtr array,
int index);
```

### Description

Returns the value of one element of a primitive array.

This function is a special case of GetByteArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
