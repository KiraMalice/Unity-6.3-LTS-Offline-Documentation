---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetByteArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetByteArrayElement.html"
source_sha256: b9f82a8995473e3cbb39baba4021fd8f0beb45e32f51cf8419e7c6f3646f98e2
---

**Method group is Obsolete**

# [AndroidJNI](AndroidJNI.md).GetByteArrayElement

## Declaration

```csharp
Obsolete 


public static byte GetByteArrayElement(IntPtr array,
int index);
```

### Description

Returns the value of one element of a primitive array.

This function is a special case of GetByteArrayRegion(), called with region size set to 1.  
  
AndroidJNI.GetByteArrayElement is obsolete. Use [AndroidJNI.GetSByteArrayElement](AndroidJNI.GetSByteArrayElement.md) instead.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
