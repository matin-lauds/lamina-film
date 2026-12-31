# Local sample offset, plate, focus, halation, raster, grain, chromatic spread
LEVELS=[
 (0,  'apex',     .261,.72,.311,.79,.63),
 (19, 'chamber',  .22,.89,.27,.84,.52),
 (35, 'venation', .30,1.12,.31,.91,.71),
 (51, 'cotyledon',   .22,.99,.26,.85,.62),
 (65, 'reflux',      .21,1.11,.19,.82,.63),
 (78, 'pappus',   .17,1.14,.19,.82,.51),
 (92, 'track',  .53,.71,1.58,.94,.87),
 (107,'whorl',  .19,.89,.31,.83,.58),
 (116,'current',.43,.89,.32,.85,.62),
 (129,'vernier',  .34,.86,.58,.79,.84),
 (141,'lamina',   .09,.97,.31,.81,.72),
 (152,'wingscale',  .29,1.03,.21,.84,.58),
    (166, 'strobe',       .92,1.07,.18,.73,.69),
 (191,'bloom',    .51,1.13,.28,.77,.74),
 (202,'rings',     .31,.94,.23,.81,.68),
 (215,'reaction',   .18,1.06,.35,.91,.67),
 (226,'capillary',   .29,.98,.27,.92,.62),
 (237,'passage',    .30,.96,.16,.81,.59),
 (247,'echo',  .59,.98,1.13,.89,.94),
 (257,'apex',     .261,.72,.311,.79,.63),
 (389,None)]

# The offsets index optical calibration curves, not output frame numbers.
# Keeping them local makes the same plate usable at any shot length and fps.
def sample_at(name, phase):
    index = next(i for i, row in enumerate(LEVELS) if row[1] == name)
    if name == 'apex':
        index = 19
    start, key, *look = LEVELS[index]
    span = 151 if key == 'apex' else LEVELS[index+1][0] - start
    coord = start + min(span-.01, max(0., phase*span))
    return index, start, coord, look
