---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/discrete-collision-detection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/discrete-collision-detection.html"
source_sha256: 0fa62054b51e7eebc1eda5f00c2c11bdc5905534d9f575b187495fc55c80410d
---

# Discrete collision detection

The **Discrete** collision detection mode uses a discrete collision detection algorithm, which checks for collisions on each physics timestep.

**Discrete** is the default collision detection mode, and by far the least computationally demanding. However, it can miss collisions that occur between physics steps, so it’s usually not suitable for fast-moving collisions.

If your collisions happen too quickly for discrete collision to pick them up, you can try one or both of the following solutions:

- Increase the frequency of physics timesteps. This can solve missed collisions for fast-moving objects, but comes with a high performance impact due to the extra calculations required.
- Use one of the [continuous collision detection (CCD)](ContinuousCollisionDetection.md) modes. These can predict collisions that might occur between physics timesteps, but they also have a higher performance impact.

Experiment with both and profile the results to find the right solution for your project.
