---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetSByteArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetSByteArrayElement.html"
source_sha256: 0cacdc1f9d36f83a832d41e303287a45c01877fb131d571a58b4d9cbf36762fa
---

# [AndroidJNI](AndroidJNI.md).SetSByteArrayElement

## Declaration

```csharp
public static void SetSByteArrayElement(IntPtr array,
int index,
sbyte val);
```

### Description

Sets the sbyte value of one element in a primitive array.

This function is a special case of SetByteArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
