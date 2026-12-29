/* See trackpad.blood. Only public API of AppKit, through the runtime of Objective-C: the build takes C. */
#include <stdint.h>

#ifndef __APPLE__
uint64_t blood_trackpad_listen(void) { return 0; }
#else
#include <CoreGraphics/CoreGraphics.h>
#include <math.h>
#include <objc/message.h>
#include <objc/runtime.h>

enum { SCROLL = 22, MAGNIFY = 30, COMMAND = 1 << 20 };

static Class wheel;      /* an NSEvent that says it is a wheel, and asks the pinch for the rest */
static const char from;  /* the pinch it was made of */
static id (*next_was)(id, SEL, unsigned long, id, id, BOOL);
static void (*send_was)(id, SEL, id);

static id pinch(id self) { return objc_getAssociatedObject(self, &from); }
#define ASK(T, o, name) ((T(*)(id, SEL))objc_msgSend)(o, sel_registerName(name))

static long type_of(id self, SEL c) { (void)self, (void)c; return SCROLL; }
static id window_of(id self, SEL c) { (void)c; return ASK(id, pinch(self), "window"); }
static long number_of(id self, SEL c) { (void)c; return ASK(long, pinch(self), "windowNumber"); }
static CGPoint place_of(id self, SEL c) { (void)c; return ASK(CGPoint, pinch(self), "locationInWindow"); }
static double time_of(id self, SEL c) { (void)c; return ASK(double, pinch(self), "timestamp"); }
static unsigned long keys_of(id self, SEL c) { (void)c; return ASK(unsigned long, pinch(self), "modifierFlags") | COMMAND; }
static unsigned long phase_of(id self, SEL c) { (void)c; return ASK(unsigned long, pinch(self), "phase"); }
static double none(id self, SEL c) { (void)self, (void)c; return 0; }
static long zero(id self, SEL c) { (void)self, (void)c; return 0; }
static BOOL yes(id self, SEL c) { (void)self, (void)c; return YES; }
/* A hundred points for each e times larger, so that the window zooms as much as the fingers do. */
static double much_of(id self, SEL c) { (void)c; return 100.0 * log(fmax(0.2, 1.0 + ASK(double, pinch(self), "magnification"))); }

static id next(id app, SEL c, unsigned long mask, id until, id mode, BOOL take) {
    id e = next_was(app, c, mask, until, mode, take);
    if (!e || !take || ASK(long, e, "type") != MAGNIFY) return e;
    id w = class_createInstance(wheel, 0);
    if (!w) return e;
    objc_setAssociatedObject(w, &from, e, OBJC_ASSOCIATION_RETAIN_NONATOMIC);
    return ASK(id, w, "autorelease");
}

/* AppKit has no use for it: only the loop of the window, which has read it by now. */
static void sent(id app, SEL c, id e) { if (!e || object_getClass(e) != wheel) send_was(app, c, e); }

uint64_t blood_trackpad_listen(void) {
    if (wheel) return 1;
    Class event = objc_getClass("NSEvent"), app = objc_getClass("NSApplication");
    if (!event || !app) return 0;
    Method n = class_getInstanceMethod(app, sel_registerName("nextEventMatchingMask:untilDate:inMode:dequeue:"));
    Method s = class_getInstanceMethod(app, sel_registerName("sendEvent:"));
    if (!n || !s) return 0;
    Class w = objc_allocateClassPair(event, "BloodPinchAsWheel", 0);
    if (!w) return 0;
    const struct { const char *name; IMP is; } all[] = {
        {"type", (IMP)type_of}, {"window", (IMP)window_of}, {"windowNumber", (IMP)number_of}, {"locationInWindow", (IMP)place_of},
        {"timestamp", (IMP)time_of}, {"modifierFlags", (IMP)keys_of}, {"phase", (IMP)phase_of}, {"momentumPhase", (IMP)zero},
        {"scrollingDeltaX", (IMP)none}, {"deltaX", (IMP)none}, {"scrollingDeltaY", (IMP)much_of}, {"deltaY", (IMP)much_of},
        {"hasPreciseScrollingDeltas", (IMP)yes}, {"clickCount", (IMP)zero}, {"buttonNumber", (IMP)zero}, {"subtype", (IMP)zero},
    };
    for (unsigned i = 0; i < sizeof all / sizeof *all; i++) {
        SEL name = sel_registerName(all[i].name);
        Method m = class_getInstanceMethod(event, name);
        if (m) class_addMethod(w, name, all[i].is, method_getTypeEncoding(m));
    }
    objc_registerClassPair(w);
    wheel = w;
    next_was = (void *)method_setImplementation(n, (IMP)next);
    send_was = (void *)method_setImplementation(s, (IMP)sent);
    return 1;
}
#endif
