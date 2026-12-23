---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.SetByteArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.SetByteArrayElement.html"
source_sha256: 9d3080bf39b83e3d21dd82d52bb61430ad114f9a410b412e7ec925a04f133553
---

**Method group is Obsolete**

# [AndroidJNI](AndroidJNI.md).SetByteArrayElement

## Declaration

```csharp
Obsolete 


public static void SetByteArrayElement(IntPtr array,
int index,
sbyte val);
```

### Description

Sets the sbyte value of one element in a primitive array.

This function is a special case of SetByteArrayRegion(), called with region size set to 1.  
  
AndroidJNI.SetByteArrayElement is obsolete. Use [AndroidJNI.SetSByteArrayElement](AndroidJNI.SetSByteArrayElement.md) instead.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
