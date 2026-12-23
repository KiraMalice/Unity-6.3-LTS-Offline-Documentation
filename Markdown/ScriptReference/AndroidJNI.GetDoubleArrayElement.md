---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetDoubleArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetDoubleArrayElement.html"
source_sha256: fa12794ca6fc97c70c5f4a84a69c30d9d0d3d3aa81b684b4b845870dd731d5ac
---

# [AndroidJNI](AndroidJNI.md).GetDoubleArrayElement

## Declaration

```csharp
public static double GetDoubleArrayElement(IntPtr array,
int index);
```

### Description

Returns the value of one element of a primitive array.

This function is a special case of GetDoubleArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
