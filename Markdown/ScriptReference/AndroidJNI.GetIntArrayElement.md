---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetIntArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetIntArrayElement.html"
source_sha256: 0fafb9c3856534c9a4f7c62373cdf4719076e138b26ba9adc7d6fd6afe0220c4
---

# [AndroidJNI](AndroidJNI.md).GetIntArrayElement

## Declaration

```csharp
public static int GetIntArrayElement(IntPtr array,
int index);
```

### Description

Returns the value of one element of a primitive array.

This function is a special case of GetIntArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
