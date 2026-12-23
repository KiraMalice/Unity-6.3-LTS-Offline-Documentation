---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetLongArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetLongArrayElement.html"
source_sha256: c0de289584aba513af134bc33e72d6f1ae4cd4f22c18b87a5b49a16db47bfb44
---

# [AndroidJNI](AndroidJNI.md).GetLongArrayElement

## Declaration

```csharp
public static long GetLongArrayElement(IntPtr array,
int index);
```

### Description

Returns the value of one element of a primitive array.

This function is a special case of GetLongArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
