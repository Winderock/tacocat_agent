import cv2
import numpy as np

def template_matching(template, img, threshold):

    template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    result = cv2.matchTemplate(template_gray, img_gray, cv2.TM_CCOEFF_NORMED)

    minv, maxv, minv_loc, maxv_loc = cv2.minMaxLoc(result)
    template_height, template_width = template.shape[:2]

    # calculate positional data with minmaxLoc (if score > thresh)
    if maxv > threshold:
        x1, y1 = maxv_loc
        x2, y2 = x1 + template_width, y1 + template_height
        return {
            'bbox': [x1, y1, x2, y2],
            'score': maxv,
            'center': [(x1 + x2) / 2, (y1 + y2) / 2],
            'feet': [(x1 + x2) / 2, y2],
        }

    else:
        return False

def match_all_templates(templates, img, threshold = 0.75):
    scores = []
    for template in templates:
        output = template_matching(template, img, threshold)

        if output == False:
            continue
        else:
            scores.append(output)

    if scores:
        best_match = max(scores, key=lambda x: x['score'])
        return best_match
    else:
        return False

cat_idle = cv2.imread('../tempmatch_tool/templates/cat_idle.png')
cat_running = cv2.imread('../tempmatch_tool/templates/cat_running.png')
cat_midair = cv2.imread('../tempmatch_tool/templates/cat_midair.png')

print(match_all_templates([cat_idle, cat_running, cat_midair], cv2.imread('../tempmatch_tool/test_imgs/test1.png'), 0.75))
