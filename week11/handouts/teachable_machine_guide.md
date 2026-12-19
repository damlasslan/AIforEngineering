# Low-code track: image or sound classifier with Teachable Machine (SEN457 · Week 11)

Teachable Machine (teachablemachine.withgoogle.com) trains an image, sound or pose classifier in the
browser. Training data stays in your browser unless you choose to save the project to Google Drive.

## Steps (about 30 minutes)
1. **Define classes** that matter for your discipline, e.g. *crack / no crack*, *corroded / clean bolt*,
   *normal / abnormal pump sound*, *correct / incorrect PPE*.
2. **Collect data**: at least 50 examples per class, varied (angle, light, distance, background).
   Keep **20 images per class aside** that you never upload for training: this is your test set.
3. **Privacy check (KVKK):** no faces, no licence plates, no company logos or confidential equipment
   without permission. Blur or crop if needed.
4. **Train** with default settings. Note epochs, batch size and learning rate (Advanced).
5. **Test** on your 20 held-out images per class. Fill the confusion matrix by hand:

   | | predicted A | predicted B |
   |---|---|---|
   | **true A** | | |
   | **true B** | | |

6. **Stress test:** 5 images under conditions you did not train on (darker, rotated, different surface).
7. **Export** the model (TensorFlow.js or Keras) and save the project link in your AI use log.

## Report (for your project)
* Accuracy on the held-out set, and on the stress test.
* Two typical errors with images, and a hypothesis why.
* Limits of validity: which conditions the model was not trained for.
* The non-AI baseline (e.g. visual inspection by a technician: time per item, error rate).
