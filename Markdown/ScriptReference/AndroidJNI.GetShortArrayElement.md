---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetShortArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetShortArrayElement.html"
source_sha256: d56038a6ec005c821490b52092974cbb33f15802e346c99925bd14f5c44395f4
---

# [AndroidJNI](AndroidJNI.md).GetShortArrayElement

## Declaration

```csharp
public static short GetShortArrayElement(IntPtr array,
int index);
```

### Description

Returns the value of one element of a primitive array.

This function is a special case of GetShortArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
