---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetIntArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetIntArrayElement.html"
source_sha256: 6938917211992d0e73d1b689ab34e8fe047d9d2ae1c70f00a42404ef6c136407
---

# [AndroidJNI](AndroidJNI.md).SetIntArrayElement

## Declaration

```csharp
public static void SetIntArrayElement(IntPtr array,
int index,
int val);
```

### Description

Sets the int value of one element in a primitive array.

This function is a special case of SetIntArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
