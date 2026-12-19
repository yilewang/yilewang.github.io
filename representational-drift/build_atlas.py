"""
Make talk/atlas/atlas_data.js: the 3D shapes for the brain regions slide.

The shapes come from the Allen mouse brain atlas (CCFv3, 25 micrometres), fetched with
brainglobe-atlasapi. The first shape is the whole brain; the others follow the order of
ATLAS_REGIONS in build_talk.py.

    pip install brainglobe-atlasapi scikit-image fast-simplification
    python build_atlas.py
"""
import base64
from pathlib import Path

import fast_simplification
import numpy as np
from brainglobe_atlasapi import BrainGlobeAtlas
from scipy import ndimage as ndi
from skimage import measure

# name on the slide -> the atlas regions it is made of (each includes its sub-regions)
REGIONS = [
    ("Hippocampus CA1", ["CA1"]),
    ("Posterior parietal cortex", ["PTLp"]),
    ("Visual cortex", ["VIS"]),
    ("Auditory cortex", ["AUD"]),
    ("Retrosplenial cortex", ["RSP"]),
    ("Orbitofrontal cortex", ["ORB"]),
    ("Medial prefrontal cortex", ["PL", "ILA"]),
    ("Postsubiculum", ["POST"]),
    ("Anterior cingulate cortex", ["ACA"]),
]
FACES = {"brain": 55000, "region": 13500}
LENGTH, CENTRE = 720.0, np.array([450.0, 215.0, 266.0])   # the frame the page draws in


def surface(mask, sigma, faces):
    """A smooth, light surface around the True part of `mask`."""
    idx = np.argwhere(mask)
    lo, hi = np.maximum(idx.min(0) - 8, 0), idx.max(0) + 9
    soft = ndi.gaussian_filter(np.pad(mask[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]].astype(np.float32), 2),
                               sigma)
    v, f, _, _ = measure.marching_cubes(soft, 0.5)
    v, f = fast_simplification.simplify(v.astype(np.float32), f.astype(np.uint32), target_count=faces)
    assert len(v) < 65536
    return v + lo - 2, f


def main():
    atlas = BrainGlobeAtlas("allen_mouse_25um")
    ann = atlas.annotation
    shapes = [surface(ann > 0, 2.0, FACES["brain"])]
    for name, parts in REGIONS:
        ids = [atlas.structures[p]["id"] for p in parts]
        ids += [d for p in parts for d in atlas.get_structure_descendants(p)
                for d in [atlas.structures[d]["id"]]]
        mask = np.isin(ann, ids)
        lab, k = ndi.label(mask)                       # drop stray specks
        sizes = ndi.sum(mask, lab, range(1, k + 1))
        mask = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s > 0.05 * sizes.max()])
        shapes.append(surface(mask, 1.3, FACES["region"]))
        print(f"{name:28s} {int(mask.sum()):8d} voxels")
    # put the brain in the frame the page expects: same centre and length as before
    lo, hi = shapes[0][0].min(0), shapes[0][0].max(0)
    scale = LENGTH / (hi[0] - lo[0])
    out = b""
    for v, f in shapes:
        v = ((v - (lo + hi) / 2) * scale + CENTRE).astype(np.float32)
        out += np.array([len(v), len(f)], np.uint32).tobytes() + v.tobytes() + f.astype(np.uint16).tobytes()
    target = Path(__file__).parent / "talk" / "atlas" / "atlas_data.js"
    target.write_text('window.ATLAS_DATA="' + base64.b64encode(out).decode() + '";\n')
    print("wrote", target, len(out), "bytes")


if __name__ == "__main__":
    main()
