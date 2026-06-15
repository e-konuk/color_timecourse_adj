import sys
print(sys.prefix)

import img_adj

# # Process all images in input_dir, modify and store in ouput_dir
# img_adj.process_directory(input_dir, output_dir, RG, BY)
# # Process single level directory in input_dir, modify and sotre in output dir
# img_adj.process_single_level_directory(input_dir, output_dir, RG, BY)

def run():
    input_dir = '/lab_data/hendersonlab/datasets/Ecoset'  # input directory
    output_dir = '/user_data/emkonuk/Scripts/imges/Ecoset_filters/RG05_BY00'  # output directory
    RG = 0.5 # red/green sensitivity parameter
    BY = 0 # blue/yellow sensitivity parameter

    # Process all images in input_dir, modify and store in ouput_dir
    img_adj.process_nested_directories(input_dir, output_dir, RG, BY)

    