def sliding_window_fixed_window(word, window_length):
    window_start = 0 
    word_length = len(word)
    window_end = window_start + window_length
    while True:
        window_end = window_start + window_length
        if window_end > word_length:
            window_end = word_length
            
        print("Sliding: ",word[window_start:window_end], window_start,window_end)
        if window_end >= word_length:
            break
        window_start = window_end
    

sliding_window_fixed_window("beghaiuahuiahuiahiaauihauendE", 3)


